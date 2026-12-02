extract_10x_barcode <- function(x) {
    x <- as.character(x)
    x <- sub("(-[0-9]+)\\.[0-9]+$", "\\1", x)
    sub("^.*_", "", x)
}

approximately_equal <- function(x, y, tolerance = 1e-6) {
    if (length(x) != length(y)) {
        return(FALSE)
    }

    finite <- is.finite(x) & is.finite(y)

    if (!all(finite)) {
        return(FALSE)
    }

    all(abs(x - y) <= tolerance)
}
