package routes

import (
	"example.com/crm-platform/services/webhookGateway/internal/controllers"
	"github.com/go-chi/chi/v5"
	"net/http"
)

func New(health controllers.HealthController) http.Handler {
	r := chi.NewRouter()
	r.Get("/health/live", health.Live)
	r.Get("/health/ready", health.Ready)
	return r
}
