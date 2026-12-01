"use client" // only necessary if you are using Next.js with the App Router.
// import { useAgentContext } from "@copilotkit/react-core/v2"; // doc line: the web package, which a React Native app does not have (FINDINGS.md #10)
import { useAgentContext } from "@copilotkit/react-native/headless"; // CHANGED: the React Native import of the same hook
import { useState } from 'react';

export function YourComponent() {
  // Create colleagues state with some sample data
  const [colleagues, setColleagues] = useState([
    { id: 1, name: "John Doe", role: "Developer" },
    { id: 2, name: "Jane Smith", role: "Designer" },
    { id: 3, name: "Bob Wilson", role: "Product Manager" }
  ]);

  // Share context with the agent
  useAgentContext({
    description: "The current user's colleagues",
    value: colleagues,
  });
  return (
    // Your custom UI component
    null // CHANGED: doc <>...</> (a placeholder; bare text outside <Text> throws on React Native)
  );
}
