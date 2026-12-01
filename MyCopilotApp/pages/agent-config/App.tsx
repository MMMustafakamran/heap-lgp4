// ADDED: this page gives no React Native App.tsx (web demo only); ConfigCard next to the rendered chat.
// Provider set up as in the quickstart (CopilotKitProvider from /headless, runtimeUrl).
import { View } from "react-native";
import { CopilotKitProvider } from "@copilotkit/react-native/headless";
import { CopilotChat } from "@copilotkit/react-native/components";
import { ConfigCard } from "./src/ConfigCard";

const runtimeUrl = "http://10.0.2.2:8312/agent-config/api/copilotkit"; // CHANGED: harness runtime for this page (emulator host 10.0.2.2)

export default function App() {
  return (
    <CopilotKitProvider runtimeUrl={runtimeUrl}>
      <View style={{ flex: 1, paddingTop: 32 }}>
        <ConfigCard />
        <CopilotChat />
      </View>
    </CopilotKitProvider>
  );
}
