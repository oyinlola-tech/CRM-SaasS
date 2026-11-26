#if canImport(SwiftUI)
import SwiftUI

public struct PreviewView: View {
    public init() {}

    public var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("CRM Platform").font(.largeTitle)
            Text("iOS Phase Zero shell")
        }.padding()
    }
}
#endif
