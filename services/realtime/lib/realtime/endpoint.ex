defmodule Realtime.Endpoint do
  use Phoenix.Endpoint, otp_app: :realtime

  socket "/socket", Realtime.UserSocket, websocket: true, longpoll: false
  plug Realtime.Router
end
