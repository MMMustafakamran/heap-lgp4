// ADDED: Copilot Runtime for the guide pages that show a LangGraph agent (port 8312). No React Native
// page wires its Python agent into the runtime; the wiring is the LangGraph quickstart's FastAPI route
// (an HttpAgent pointing at the FastAPI agent server; linked from Readables). One runtime per page, mounted
// at /<page-id>/api/copilotkit, with the page's agent under the id the page's own code uses (`default`
// unless the page names another: researcher, gen-ui-interrupt, interrupt-headless).
// Built like the quickstart's server.ts (createCopilotNodeListener, cors: true).
import { createServer, type IncomingMessage, type ServerResponse } from "node:http";
import { HttpAgent } from "@ag-ui/client";
import { CopilotRuntime } from "@copilotkit/runtime/v2";
import { createCopilotNodeListener } from "@copilotkit/runtime/v2/node";

const AGENT_SERVER = process.env.AGENT_SERVER_URL ?? "http://localhost:8313";
const PAGES: Record<string, { path: string; ids?: string[] }> = {
  "frontend-tools": { path: "/frontend-tools" },
  "tool-based": { path: "/tool-based" },
  "tool-rendering": { path: "/tool-rendering" },
  "state-rendering": { path: "/state-rendering", ids: ["default", "researcher"] },
  "shared-state": { path: "/shared-state" },
  "state-streaming": { path: "/state-streaming" },
  "agent-readonly": { path: "/agent-readonly" },
  "human-in-the-loop": { path: "/human-in-the-loop" },
  "use-interrupt": { path: "/use-interrupt", ids: ["gen-ui-interrupt"] },
  "headless-interrupts": { path: "/headless-interrupts", ids: ["interrupt-headless"] },
  "governed-actions-interrupt": { path: "/governed-actions-interrupt" },
  "readables-graph": { path: "/readables-graph" },
  "readables-prebuilt": { path: "/readables-prebuilt/" },
  configurable: { path: "/configurable" },
  guardrails: { path: "/guardrails" },
  subagents: { path: "/subagents" },
  "programmatic-control": { path: "/programmatic-control" },
  "agent-config": { path: "/agent-config" },
};

type Listener = (req: IncomingMessage, res: ServerResponse) => unknown;
const listeners: [string, Listener][] = Object.entries(PAGES).map(([page, { path, ids }]) => {
  const agents = Object.fromEntries((ids ?? ["default"]).map((id) => [id, new HttpAgent({ url: `${AGENT_SERVER}${path}` })]));
  const runtime = new CopilotRuntime({ agents });
  return [`/${page}/`, createCopilotNodeListener({ runtime, basePath: `/${page}/api/copilotkit`, cors: true }) as Listener];
});

const port = Number(process.env.PORT ?? 8312);
createServer((req, res) => {
  const hit = listeners.find(([prefix]) => (req.url ?? "").startsWith(prefix));
  if (hit) return hit[1](req, res);
  res.writeHead(req.url === "/" ? 200 : 404, { "content-type": "text/plain" });
  res.end(req.url === "/" ? "page runtimes: " + Object.keys(PAGES).join(", ") : "not found");
}).listen(port, () => console.log(`page runtimes listening at http://localhost:${port}/<page>/api/copilotkit`));
