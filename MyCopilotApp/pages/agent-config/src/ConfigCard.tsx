// ADDED: the page has no React Native frontend (FINDINGS.md #3): its Code tab is the web demo only
// (Next.js page.tsx / config-card.tsx with <select> elements and @copilotkit/react-core/v2). This stand-in
// keeps the demo's config shape (tone / expertise / responseLength, config-types.ts) and publishes it with
// useAgentContext, the hook the page names ("the frontend publishes a typed object").
import { useState } from "react";
import { Button, Text, View } from "react-native";
import { useAgentContext } from "@copilotkit/react-native/headless";

type Tone = "professional" | "casual" | "enthusiastic";
const TONES: Tone[] = ["professional", "casual", "enthusiastic"];

export function ConfigCard() {
  const [tone, setTone] = useState<Tone>("professional");
  const [expertise] = useState("intermediate");
  const [responseLength] = useState("concise");

  useAgentContext({
    description: "Agent config: the user's response preferences (tone, expertise, responseLength)",
    value: { tone, expertise, responseLength },
  });

  return (
    <View style={{ padding: 12, gap: 6 }}>
      <Text style={{ fontWeight: "600" }}>Tone: {tone}</Text>
      <View style={{ flexDirection: "row", gap: 6 }}>
        {TONES.map((t) => (
          <Button key={t} title={t} onPress={() => setTone(t)} />
        ))}
      </View>
    </View>
  );
}
