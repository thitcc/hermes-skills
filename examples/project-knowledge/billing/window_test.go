package billing

import "testing"

func TestWindow(t *testing.T) {
	for _, c := range []struct {
		day     string
		elapsed int
		want    bool
	}{
		{"2026-05-31", 10, true}, {"2026-05-31", 11, false},
		{"2026-06-01", 14, true}, {"2026-06-01", 15, false},
		{"2026-06-05", 18, false}, {"2026-06-05", -1, false},
	} {
		if got := Eligible(c.day, c.elapsed); got != c.want {
			t.Errorf("%s day %d: got %v, want %v", c.day, c.elapsed, got, c.want)
		}
	}
}
