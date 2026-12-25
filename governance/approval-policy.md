# Approval policy

1. Inspect the relevant repositories and state assumptions.
2. Create a versioned plan in `plans/pending/` with an exact plan ID.
3. Stop until the user explicitly approves that exact ID (a clear “please do it” is
   approval when the current plan is unambiguous).
4. Move the plan to `plans/approved/` before implementation and record the approval.
5. Material scope changes require a new plan and approval.
6. Move completed plans to `plans/completed/` with validation evidence.

Business requirements and architecture are separate approval gates. Development agents
must receive both approved artifacts before implementation starts.

This is procedural guidance, not a security boundary.
