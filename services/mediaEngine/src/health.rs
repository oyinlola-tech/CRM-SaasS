use axum::{Json, Router, routing::get};
use serde::Serialize;

#[derive(Serialize)]
struct Health {
    service: &'static str,
    status: &'static str,
}

async fn live() -> Json<Health> {
    Json(Health {
        service: "mediaEngine",
        status: "live",
    })
}
async fn ready() -> Json<Health> {
    Json(Health {
        service: "mediaEngine",
        status: "ready",
    })
}

pub fn router() -> Router {
    Router::new()
        .route("/health/live", get(live))
        .route("/health/ready", get(ready))
}
