#![forbid(unsafe_code)]
pub mod apis;
pub mod configs;
pub mod constants;
pub mod controllers;
pub mod core;
pub mod databases;
pub mod dtos;
pub mod enums;
pub mod errors;
pub mod events;
pub mod health;
pub mod interfaces;
pub mod jobs;
pub mod loaders;
pub mod middlewares;
pub mod models;
pub mod policies;
pub mod repositories;
pub mod routes;
pub mod services;

#[cfg(test)]
mod tests;
