# The same replay in base R (no packages).
#
# The cells equal NumPy's legacy normal stream, np.random.seed(s); np.random.normal(mean, sd, n).
# R's default generator is the same Mersenne Twister, so this script
#   1. builds NumPy's seeded state (init_genrand(seed), 624 words) and loads it into .Random.seed,
#   2. reads the raw 32-bit words back through runif() (R returns word * 2^-32 for this generator),
#   3. forms NumPy's 53-bit doubles from pairs of words and its polar Box-Muller normals,
# then applies mean + sd * z and compares every cell of dataset.csv, as replay.py does.

mod32 <- 4294967296

xor32 <- function(a, b) {        # xor of two 32-bit unsigned numbers held as doubles
  ah <- a %/% 65536; al <- a %% 65536; bh <- b %/% 65536; bl <- b %% 65536
  bitwXor(as.integer(ah), as.integer(bh)) * 65536 + bitwXor(as.integer(al), as.integer(bl))
}

mul32 <- function(a, m) {        # (a * m) mod 2^32 without losing precision
  ah <- a %/% 65536; al <- a %% 65536; mh <- m %/% 65536; ml <- m %% 65536
  ((((ah * ml + al * mh) %% 65536) * 65536) + al * ml) %% mod32
}

numpy_state <- function(seed) {  # NumPy RandomState(seed): init_genrand
  mt <- numeric(624)
  mt[1] <- seed %% mod32
  for (i in 2:624) {
    prev <- mt[i - 1]
    mt[i] <- (mul32(xor32(prev, prev %/% 1073741824), 1812433253) + (i - 1)) %% mod32   # prev >> 30
  }
  mt
}

numpy_normals <- function(seed, n) {
  mt <- numpy_state(seed)
  signed <- ifelse(mt >= 2^31, mt - mod32, mt)
  RNGkind("Mersenne-Twister")
  assign(".Random.seed", c(10403L, 624L, as.integer(signed)), envir = .GlobalEnv)
  words <- runif(8 * n + 64) * mod32            # raw 32-bit words, in order
  pos <- 0
  next_double <- function() {                   # NumPy random_sample(): 53 bits from two words
    a <- words[pos + 1] %/% 32; b <- words[pos + 2] %/% 64
    pos <<- pos + 2
    (a * 67108864 + b) / 9007199254740992
  }
  z <- numeric(n); i <- 0; have <- FALSE; saved <- 0
  while (i < n) {
    if (have) { i <- i + 1; z[i] <- saved; have <- FALSE; next }
    repeat {
      x1 <- 2 * next_double() - 1; x2 <- 2 * next_double() - 1
      r2 <- x1 * x1 + x2 * x2
      if (r2 < 1 && r2 != 0) break
    }
    f <- sqrt(-2 * log(r2) / r2)
    saved <- f * x1; have <- TRUE
    i <- i + 1; z[i] <- f * x2
  }
  z
}

columns <- list(
  list("ERITHROCYTES C.MYDAS", "Pb (ng/g)", 7, 48.738, 24.553, rbind(c(25, 29, 50, -1), c(31, 32, 43, -1), c(37, 76, 0, 1))),
  list("ERITHROCYTES C.MYDAS", "Cd (ng/g)", 42, 280.38, 147.416, rbind(c(25, 29, 0, 1), c(30, 31, 6, 1), c(40, 42, 16, 1), c(69, 70, 35, 1))),
  list("ERITHROCYTES L.OLIVACEA", "Pb (ng/g)", 123, 42.589, 15.555, rbind(c(25, 44, 24, 1))),
  list("ERITHROCYTES L.OLIVACEA", "Cd (ng/g)", 21, 2915.855, 895.957, rbind(c(25, 69, 0, 1))),
  list("PLASMA C.MYDAS", "Fe (μg/g)", 707, 44.596, 13.767, rbind(c(12, 56, 0, 1))),
  list("PLASMA C.MYDAS", "Mg (μg/g)", 0, 699.2398, 136.5498, rbind(c(12, 56, 0, 1))),
  list("PLASMA C.MYDAS", "Pb (ng/g)", 2, 93.7901, 24.3857, rbind(c(12, 56, 0, 1))),
  list("PLASMA C.MYDAS", "Cd (ng/g)", 1, 94.4788, 26.8585, rbind(c(12, 56, 0, 1))),
  list("PLASMA L.OLIVACEA", "Fe (μg/g)", 202, 19.998, 15.893, rbind(c(42, 105, 0, 1))),
  list("PLASMA L.OLIVACEA", "Mg (μg/g)", 404, 718.5146, 114.7372, rbind(c(42, 68, 0, 1), c(69, 105, 28, 1))),
  list("PLASMA L.OLIVACEA", "Pb (ng/g)", 505, 129.5426, 58.2338, rbind(c(39, 105, 0, 1))),
  list("PLASMA L.OLIVACEA", "Cd (ng/g)", 606, 756.617, 300.841, rbind(c(39, 105, 0, 1)))
)
expected <- c(23, 12, 16, 8, 43, 39, 45, 45, 23, 39, 45, 38)

d <- read.csv("dataset.csv", check.names = FALSE, colClasses = "character", encoding = "UTF-8")
total_rep <- 0; total <- 0; ok <- TRUE
for (j in seq_along(columns)) {
  cl <- columns[[j]]
  sheet <- cl[[1]]; col <- cl[[2]]; seed <- cl[[3]]; m <- cl[[4]]; s <- cl[[5]]; segs <- cl[[6]]
  n_draws <- max(segs[, 3], segs[, 3] + segs[, 4] * (segs[, 2] - segs[, 1])) + 1
  x <- m + s * numpy_normals(seed, n_draws)
  n_rep <- 0; n_all <- 0
  for (g in seq_len(nrow(segs))) {
    for (r in segs[g, 1]:segs[g, 2]) {
      k <- segs[g, 3] + segs[g, 4] * (r - segs[g, 1])
      pub <- as.numeric(d[d$sheet == sheet & as.integer(d$row) == r, col])
      if (abs(round(x[k + 1], 2) - pub) < 1e-9) n_rep <- n_rep + 1
      n_all <- n_all + 1
    }
  }
  cat(sprintf("%s %s: seed %d: %d of %d cells reproduced\n", sheet, col, seed, n_rep, n_all))
  if (n_rep != expected[j]) ok <- FALSE
  total_rep <- total_rep + n_rep; total <- total + n_all
}
cat(sprintf("%d of %d claimed cells reproduced in R (%d cells in 12 columns examined)\n",
            total_rep, sum(expected), total))
if (!ok || total_rep != sum(expected)) quit(status = 1)
