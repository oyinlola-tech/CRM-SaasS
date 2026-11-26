FROM hexpm/elixir:1.18.3-erlang-27.3.4.2-alpine-3.21.3 AS build
WORKDIR /app
ENV MIX_ENV=prod
COPY mix.exs mix.lock ./
COPY config ./config
RUN mix local.hex --force && mix local.rebar --force && mix deps.get --only prod
COPY lib ./lib
RUN mix release
FROM alpine:3.21
RUN apk add --no-cache openssl ncurses-libs libstdc++
WORKDIR /app
COPY --from=build /app/_build/prod/rel/realtime ./
USER 65532:65532
CMD ["/app/bin/realtime", "start"]
