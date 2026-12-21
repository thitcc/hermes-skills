package jobs

import "example.local/returns/billing"

// RetryAllowed rechecks the original order, not the date of the retry.
func RetryAllowed(orderDate string, elapsed int) bool {
	return billing.Eligible(orderDate, elapsed)
}
