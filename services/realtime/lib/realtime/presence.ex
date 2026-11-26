defmodule Realtime.Presence do
  @moduledoc "Tracks ephemeral presence after channels gain authenticated joins."
  use Phoenix.Presence,
    otp_app: :realtime,
    pubsub_server: Realtime.PubSub
end
