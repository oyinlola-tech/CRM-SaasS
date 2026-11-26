import Foundation
import Testing
@testable import CRMPlatformApp

@Test func localDatabaseOpens() throws {
    let path = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString).path
    let database = try LocalDatabase(path: path)
    #expect(database.queue.path == path)
}
