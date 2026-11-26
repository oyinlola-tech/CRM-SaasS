defmodule Realtime.Application do
  @moduledoc "Supervises the realtime service's PubSub, Presence, and endpoint processes."
  use Application

  @impl true
  def start(_type, _args) do
    children = [
      {Phoenix.PubSub, name: Realtime.PubSub},
      Realtime.Presence,
      Realtime.Endpoint
    ]

    Supervisor.start_link(children, strategy: :one_for_one, name: Realtime.Supervisor)
  end
end
