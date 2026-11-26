package configs

import (
	"fmt"
	"net"
	"os"
)

type Config struct{ Address string }

func Load() (Config, error) {
	address := os.Getenv("HTTP_ADDRESS")
	if address == "" {
		address = ":8080"
	}
	_, port, err := net.SplitHostPort(address)
	if err != nil || port == "" {
		return Config{}, fmt.Errorf("HTTP_ADDRESS must be a valid host:port address")
	}
	return Config{Address: address}, nil
}
