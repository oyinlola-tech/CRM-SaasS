defmodule Realtime.RouterTest do
  use ExUnit.Case, async: true
  import Plug.Test

  test "serves health without sensitive details" do
    for path <- ["/health/live", "/health/ready"] do
      conn = conn(:get, path) |> Realtime.Router.call(Realtime.Router.init([]))
      assert conn.status == 200
      refute conn.resp_body =~ "secret"
    end
  end
end
