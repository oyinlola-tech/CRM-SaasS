package com.ansofra.crm.shared

import kotlinx.serialization.Serializable

@Serializable
data class SyncScope(
  val organizationId: String,
  val workspaceId: String,
  val cellId: String,
)

@Serializable
data class SyncCursor(
  val value: String?,
)
