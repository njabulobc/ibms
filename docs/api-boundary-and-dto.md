# API Boundary and DTO Convention

## External boundaries

- **REST** is the default external interface for operational modules.
- **GraphQL** is used for reporting/analytics read models where cross-domain aggregation is required.
- **Internal contracts** use explicit command/query interfaces and event payloads between modules.

## Module boundary rules

1. No module reads another module's persistence tables directly.
2. Cross-module interactions occur via REST endpoints, internal service contracts, or published events.
3. Every module keeps its own DTOs and maps to internal entities at module boundaries.

## DTO naming convention

- Request DTO: `<Domain><Action>RequestDto`
- Response DTO: `<Domain><Action>ResponseDto`
- Resource DTO: `<Domain>Dto`
- Event DTO: `<Domain><Action>EventDto`

Examples:

- `ClientCreateRequestDto`
- `PolicyIssueResponseDto`
- `ClaimDto`
- `PremiumAllocationPostedEventDto`
