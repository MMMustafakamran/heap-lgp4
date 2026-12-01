// ADDED: this page gives no App.tsx; it mounts HeadlessInterruptPanel (no chat, as the page says).
// Provider set up as on Pausing the Agent for Input ("Provider setup": CopilotKitProvider, runtimeUrl).
import { View } from "react-native";
import { CopilotKitProvider } from "@copilotkit/react-native/headless";
import { HeadlessInterruptPanel } from "./src/HeadlessInterruptPanel";

const runtimeUrl = "http://10.0.2.2:8312/headless-interrupts/api/copilotkit"; // CHANGED: harness runtime for this page (emulator host 10.0.2.2)

export default function App() {
  return (
    <CopilotKitProvider runtimeUrl={runtimeUrl}>
      <View style={{ flex: 1, paddingTop: 48, paddingHorizontal: 16 }}>
        <HeadlessInterruptPanel />
      </View>
    </CopilotKitProvider>
  );
}
