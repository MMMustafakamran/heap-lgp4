// ADDED: this page has no frontend code; a rendered chat on the page's agent, set up as in the quickstart
// (CopilotKitProvider from /headless, runtimeUrl) and Prebuilt Components (CopilotChat).
import { CopilotKitProvider } from "@copilotkit/react-native/headless";
import { CopilotChat } from "@copilotkit/react-native/components";

const runtimeUrl = "http://10.0.2.2:8312/configurable/api/copilotkit"; // CHANGED: harness runtime for this page (emulator host 10.0.2.2)

export default function App() {
  return (
    <CopilotKitProvider runtimeUrl={runtimeUrl}>
      <CopilotChat agentName="default" />
    </CopilotKitProvider>
  );
}
