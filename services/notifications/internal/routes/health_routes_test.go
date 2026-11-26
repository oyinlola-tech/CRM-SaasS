package routes

import (
	"example.com/crm-platform/services/notifications/internal/controllers"
	"net/http/httptest"
	"testing"
)

func TestHealthEndpoints(t *testing.T) {
	handler := New(controllers.NewHealthController("notifications"))
	for _, path := range []string{"/health/live", "/health/ready"} {
		response := httptest.NewRecorder()
		handler.ServeHTTP(response, httptest.NewRequest("GET", path, nil))
		if response.Code != 200 {
			t.Fatalf("%s: got %d, want 200", path, response.Code)
		}
	}
}
