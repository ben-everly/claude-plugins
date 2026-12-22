package audit

import (
	"encoding/csv"
	"io"
	"time"
)

// Entry is one audit log row.
type Entry struct {
	At      time.Time
	ActorID string
	Action  string
	Target  string
}

// Export writes every entry between from and to as CSV.
func Export(w io.Writer, store Store, from, to time.Time) error {
	entries, err := store.Between(from, to)
	if err != nil {
		return err
	}
	cw := csv.NewWriter(w)
	cw.Write([]string{"at", "actor_id", "action", "target"})
	for _, e := range entries {
		cw.Write([]string{e.At.Format(time.RFC3339), e.ActorID, e.Action, e.Target})
	}
	cw.Flush()
	return cw.Error()
}
