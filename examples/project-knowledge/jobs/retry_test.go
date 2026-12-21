package jobs

import "testing"

func TestRetry(t *testing.T) {
	if RetryAllowed("2026-05-31", 11) || !RetryAllowed("2026-06-01", 14) {
		t.Fatal("retry used a different policy")
	}
}
