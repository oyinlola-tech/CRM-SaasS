package main

import (
	"context"
	"errors"
	"example.com/crm-platform/services/webhookGateway/internal/configs"
	"example.com/crm-platform/services/webhookGateway/internal/controllers"
	"example.com/crm-platform/services/webhookGateway/internal/routes"
	"log/slog"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"
)

func main() {
	config, err := configs.Load()
	if err != nil {
		slog.Error("configuration failed", "error", err)
		os.Exit(2)
	}
	server := &http.Server{Addr: config.Address, Handler: routes.New(controllers.NewHealthController("webhookGateway")), ReadHeaderTimeout: 5 * time.Second}
	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()
	go func() {
		<-ctx.Done()
		shutdown, cancel := context.WithTimeout(context.Background(), 10*time.Second)
		defer cancel()
		if err := server.Shutdown(shutdown); err != nil {
			slog.Error("shutdown failed", "error", err)
		}
	}()
	slog.Info("service starting", "service", "webhookGateway", "address", config.Address)
	if err := server.ListenAndServe(); err != nil && !errors.Is(err, http.ErrServerClosed) {
		slog.Error("server failed", "error", err)
		os.Exit(1)
	}
}
