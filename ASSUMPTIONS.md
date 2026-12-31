# T008 · Decisions before extraction

| Question | Assumption | Reason | Consequence if wrong |
|---|---|---|---|
| What is observed? | Treat published corrected cross sections as operational inferences (E2), fitted responses as model parameters (E3), and any dependence on simulation tuned to this data class as E4. | The tables are downstream of detector records. | Revise the affected tier from documented provenance and limit the claim to the verified stage. |
| Which rows measure the same response? | Require common charge, compatible conventions and exact nominal \(x,Q^2\) labels for the primary comparison. | Interpolation in either coordinate adds a shape assumption. | Ambiguous rounded labels or differing bin corrections weaken the comparison. Report lost coverage. |
| What does withholding mean? | Keep targets out of response fitting and nuisance tuning. Check earlier use in calibration separately. | Publication may couple energies before the split. | Restrict claims to prediction conditional on shared processing. |
| How are errors shared? | Use documented source identities and signs. Leave uncertain links open for sensitivity checks. | A common shift can cancel in a difference. Equal column names alone do not establish correlation. | A verdict that depends on a disputed link stays conditional. |
| What is the scope of the physics test? | Use the two-response approximation only where omitted interaction terms are negligible or controlled. | An additional energy dependence could mimic failure. | Narrow the eligible domain or leave the cause unresolved. |
