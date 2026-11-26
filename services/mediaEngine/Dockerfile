FROM rust:1.99-bookworm AS build
WORKDIR /src
COPY Cargo.toml Cargo.lock ./
COPY src ./src
RUN cargo build --release
FROM gcr.io/distroless/cc-debian12:nonroot
COPY --from=build /src/target/release/media-engine /media-engine
USER nonroot:nonroot
EXPOSE 8080
ENTRYPOINT ["/media-engine"]
