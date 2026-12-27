import Lean

open Lean Elab Command

-- Each string is elaborated against the original environment, never its predecessor.
def checkOne (source name : String) : CommandElabM String := do
  let opts := (← getOptions).setBool `autoImplicit false |>.setNat `maxHeartbeats 400000
  let (env, msgs) ← Lean.Elab.process source (← getEnv) opts
  if msgs.hasErrors then
    for m in msgs.toList do
      if m.severity == .error then
        let msg ← m.data.toString
        if (msg.splitOn "heartbeats").length > 1 then return "resource_timeout"
        if (msg.splitOn "unsolved goals").length > 1 then return "unsolved_goals"
    return "type_error"
  let n := Name.mkSimple name
  unless (← getEnv).find? n |>.isNone do return "name_collision"
  let some (.thmInfo _) := env.find? n | return "missing_theorem"
  let axs ← withEnv env (collectAxioms n)
  unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
    return "disallowed_proof"
  return "accepted"
