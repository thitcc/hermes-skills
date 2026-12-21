package billing

// Eligible reports whether a return is on time for an ISO order date and elapsed calendar days.
func Eligible(orderDate string, elapsed int) bool {
	limit := 10
	if orderDate >= "2026-06-01" {
		limit = 14
	}
	return elapsed >= 0 && elapsed <= limit
}
