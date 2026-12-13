#!/usr/bin/env node
/**
 * Clearstream Apify — Sub-Second Standby REST + Native Streamable-HTTP MCP Example
 * Usage: APIFY_TOKEN=apify_api_... node examples/standby_mcp_demo.mjs
 */
const TOKEN = process.env.APIFY_TOKEN;
if (!TOKEN) {
  console.error('Set APIFY_TOKEN first (free $5/mo at https://console.apify.com/settings/integrations)');
  process.exit(1);
}

// 1. Synchronous REST API call (returns dataset JSON items directly)
const restRes = await fetch('https://api.apify.com/v2/acts/clearstream~youtube-transcript-chapters-mcp/run-sync-get-dataset-items', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${TOKEN}`,
  },
  body: JSON.stringify({
    urls: ['https://www.youtube.com/watch?v=dQw4w9WgXcQ'],
    includeMarkdown: true,
    includeRagChunks: true,
  }),
});
console.log('Sync REST status:', restRes.status, await restRes.json());

// 2. Native Apify Streamable-HTTP MCP JSON-RPC 2.0 call
const mcpRes = await fetch('https://mcp.apify.com/?tools=clearstream/youtube-transcript-chapters-mcp', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    Accept: 'application/json, text/event-stream',
    Authorization: `Bearer ${TOKEN}`,
  },
  body: JSON.stringify({
    jsonrpc: '2.0',
    id: 1,
    method: 'tools/list',
  }),
});
console.log('Native MCP tools/list:', mcpRes.status, await mcpRes.text());
