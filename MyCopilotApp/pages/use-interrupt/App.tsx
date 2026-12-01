import { CopilotKitProvider } from "@copilotkit/react-native/headless";
import { MeetingChat } from "./src/MeetingChat";

const runtimeUrl = "http://10.0.2.2:8312/use-interrupt/api/copilotkit"; // CHANGED: emulator host 10.0.2.2 and harness runtime for this page (doc: localhost:8200)

export default function App() {
  return (
    <CopilotKitProvider runtimeUrl={runtimeUrl}>
      <MeetingChat />
    </CopilotKitProvider>
  );
}
