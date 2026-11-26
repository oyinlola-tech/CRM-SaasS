#![forbid(unsafe_code)]
use std::net::SocketAddr;

#[tokio::main]
async fn main() {
    tracing_subscriber::fmt().with_env_filter("info").init();
    let address: SocketAddr = "0.0.0.0:8080".parse().expect("static socket address");
    let listener = tokio::net::TcpListener::bind(address)
        .await
        .expect("bind HTTP listener");
    axum::serve(listener, media_engine::health::router())
        .with_graceful_shutdown(async {
            let _ = tokio::signal::ctrl_c().await;
        })
        .await
        .expect("serve HTTP");
}
