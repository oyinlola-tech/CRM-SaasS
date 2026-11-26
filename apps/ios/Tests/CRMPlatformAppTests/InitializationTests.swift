import Foundation
import XCTest
@testable import CRMPlatformApp

final class InitializationTests: XCTestCase {
    func testURLSessionProvidesTheConfiguredHTTPTransport() {
        let transport: any HTTPTransport = URLSession.shared
        XCTAssertNotNil(transport)
    }
}
