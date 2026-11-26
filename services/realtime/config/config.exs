import Config

config :realtime, Realtime.Endpoint,
  url: [host: "localhost"],
  adapter: Bandit.PhoenixAdapter,
  server: true,
  http: [ip: {0, 0, 0, 0}, port: 4000],
  secret_key_base: String.duplicate("local-only-secret-key-base-", 3),
  pubsub_server: Realtime.PubSub,
  live_view: [signing_salt: "local-only"]

config :phoenix, :json_library, Jason
