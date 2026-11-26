package controllers

import (
	"encoding/json"
	"net/http"
)

type HealthController struct{ service string }

func NewHealthController(service string) HealthController               { return HealthController{service: service} }
func (c HealthController) Live(w http.ResponseWriter, _ *http.Request)  { c.respond(w, "live") }
func (c HealthController) Ready(w http.ResponseWriter, _ *http.Request) { c.respond(w, "ready") }
func (c HealthController) respond(w http.ResponseWriter, state string) {
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(map[string]string{"service": c.service, "status": state})
}
