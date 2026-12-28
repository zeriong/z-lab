// Drives hooks/register.ts with a stand-in host: node module.mjs <register.ts> <percentUsed> <resetsAt> [<command>] [<prompt>] [<origin>]
import { pathToFileURL } from 'node:url'
const [file, used, resetsAt, command, prompt, origin] = process.argv.slice(2)
const { register } = await import(pathToFileURL(file).href)
const handlers = {}
register((name, fn) => { handlers[name] = fn; return { catch: () => {} } })
let asked = 0
const files = new Map([['/x/because-i-needed/budget.json', '{"percent":80}']])
const $ = {
  env: { get: async name => (name === 'XDG_CONFIG_HOME' ? '/x' : undefined) },
  fs: { exists: async p => files.has(p), read: async p => files.get(p), write: async (p, t) => void files.set(p, t) },
  session: { id: async () => 's' }, ui: { ask: async () => { asked += 1; return '예' } }, turn: { abort: async () => {} },
}
await handlers['session.measure']($, { rateLimits: [{ kind: 'five_hour', percentUsed: Number(used), resetsAt }] }, async () => {})
if (prompt && handlers['prompt.submit'])
  await handlers['prompt.submit']($, { text: prompt, origin: { kind: origin ?? 'composer' } }, async () => {})
const result = await handlers['tool.call']($, { tool: 'Bash', command: command ?? 'ls' }, async () => 'ran')
console.log(JSON.stringify({ asked, result }))
