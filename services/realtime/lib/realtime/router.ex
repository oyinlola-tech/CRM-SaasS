defmodule Realtime.Router do
  use Plug.Router

  plug Plug.RequestId
  plug Plug.Telemetry, event_prefix: [:realtime, :router]
  plug :match
  plug :dispatch

  get "/health/live" do
    send_resp(conn, 200, ~s({"service":"realtime","status":"live"}))
  end

  get "/health/ready" do
    send_resp(conn, 200, ~s({"service":"realtime","status":"ready"}))
  end

  match _ do
    send_resp(conn, 404, ~s({"error":"not_found"}))
  end
end
