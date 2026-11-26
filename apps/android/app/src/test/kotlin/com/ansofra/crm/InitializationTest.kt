package com.ansofra.crm

import org.junit.Assert.assertEquals
import org.junit.Test

class InitializationTest {
    @Test
    fun projectIdentityIsStable() {
        assertEquals("CRM Platform", AppIdentity.DISPLAY_NAME)
    }

    @Test
    fun shellIsExplicitlyLabeledAsUnfinished() {
        assertEquals("Android Phase Zero shell", AppIdentity.PHASE_LABEL)
    }
}
