import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Page addresses will contain case IDs later, so do not print them.
  logging: { incomingRequests: false },
  // Do not add extra instruction files to the project.
  agentRules: false,
  experimental: { agentUpgrade: false },
};

export default nextConfig;
