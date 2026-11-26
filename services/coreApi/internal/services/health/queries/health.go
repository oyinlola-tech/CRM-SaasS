package queries

import "context"

type Health struct{ Service string }

func (h Health) Live(context.Context) bool  { return true }
func (h Health) Ready(context.Context) bool { return true }
