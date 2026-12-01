// ADDED: this page gives no App.tsx; the card renders in the rendered chat ("The rendered CopilotChat from
// /components draws the card after the last message"). Provider set up as in the quickstart.
import { View } from "react-native";
import { CopilotKitProvider } from "@copilotkit/react-native/headless";
import { CopilotChat } from "@copilotkit/react-native/components";
import { useGovernedActionApproval } from "./src/GovernedActionApproval";

const runtimeUrl = "http://10.0.2.2:8312/governed-actions-interrupt/api/copilotkit"; // CHANGED: harness runtime for this page (emulator host 10.0.2.2)

function Approval() { // ADDED: registers the page's interrupt approval for the chat's agent
  useGovernedActionApproval("default");
  return null;
}

export default function App() {
  return (
    <CopilotKitProvider runtimeUrl={runtimeUrl}>
      <View style={{ flex: 1, paddingTop: 32 }}>
        <Approval />
        <CopilotChat agentName="default" />
      </View>
    </CopilotKitProvider>
  );
}
