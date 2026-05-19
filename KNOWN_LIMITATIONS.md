# Known Limitations

        Upbit Safe Automation Lab is intentionally conservative. Public trust matters more than pretending the project is a complete hosted product.

        ## Current Limits

        - No live order execution path is provided.
- Public fixtures are educational and not trading recommendations.
- Exchange terms, local law, and risk controls are outside the public demo scope.

        ## Architecture Tradeoffs

        - Fixture-first onboarding is safer than live demos, but less visually exciting.
        - Markdown-first structure works across agent tools, but does not enforce behavior unless teams run validation.
        - Approval gates slow down automation, but they make publishing, messaging, and finance workflows reviewable.

        ## Known Issues

        - Finance automation attracts unsafe copy-paste behavior; docs must keep repeating the offline/read-only boundary.
- Mock execution can be misunderstood as paper trading unless labeled clearly.

        ## Future Work

        - Gate-state unit tests.
- Journal integrity validator.
- Read-only telemetry dashboard fixture.

