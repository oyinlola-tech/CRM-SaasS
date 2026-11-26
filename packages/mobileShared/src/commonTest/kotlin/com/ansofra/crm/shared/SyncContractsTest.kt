package com.ansofra.crm.shared

import kotlin.test.Test
import kotlin.test.assertEquals

class SyncContractsTest {
  @Test fun cursorCanRepresentInitialSync() {
    assertEquals(null, SyncCursor(null).value)
  }
}
