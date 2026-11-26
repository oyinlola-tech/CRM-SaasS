defmodule Realtime.WorkspaceChannel do
  @moduledoc "Workspace channel boundary; joins remain denied until identity checks exist."
  use Phoenix.Channel

  @impl true
  def join(_topic, _payload, _socket), do: {:error, %{reason: "unauthenticated"}}
end
