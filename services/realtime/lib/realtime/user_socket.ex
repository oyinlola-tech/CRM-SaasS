defmodule Realtime.UserSocket do
  use Phoenix.Socket

  channel "workspace:*", Realtime.WorkspaceChannel

  @impl true
  def connect(_params, _socket, _connect_info), do: :error

  @impl true
  def id(_socket), do: nil
end
