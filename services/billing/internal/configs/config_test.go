package configs

import "testing"

func TestLoadUsesSafeLocalAddress(t *testing.T) {
	t.Setenv("HTTP_ADDRESS", "")
	config, err := Load()
	if err != nil {
		t.Fatal(err)
	}
	if config.Address != ":8080" {
		t.Fatalf("got %q, want :8080", config.Address)
	}
}

func TestLoadRejectsInvalidAddress(t *testing.T) {
	t.Setenv("HTTP_ADDRESS", "invalid")
	if _, err := Load(); err == nil {
		t.Fatal("expected invalid address error")
	}
}
