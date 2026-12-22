import { Card, Metric, Text } from "@tremor/react";

function App() {
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <h1 className="mb-6 text-3xl font-bold text-gray-900">
        CogniStream
      </h1>

      <Card className="max-w-sm">
        <Text>Total Commits</Text>
        <Metric>128</Metric>
      </Card>
    </div>
  );
}

export default App;