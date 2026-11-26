%{
  configs: [
    %{
      name: "default",
      files: %{included: ["lib/", "test/"]},
      checks: [
        {Credo.Check.Consistency.TabsOrSpaces, force: :spaces},
        {Credo.Check.Readability.MaxLineLength, max_length: 120}
      ]
    }
  ]
}
