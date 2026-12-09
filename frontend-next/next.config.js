/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Allow connecting to local FastAPI during development
  async rewrites() {
    return [];
  },
};

module.exports = nextConfig;
