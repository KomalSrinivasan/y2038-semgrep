// ruleid: y2038-js-read-int32
const a = new Date(buf.readInt32LE(off) * 1000);
// ruleid: y2038-js-read-int32
const b = new Date(1000 * view.getInt32(0, true));
// ruleid: y2038-js-read-int32
const createdAt = buf.readInt32BE(0);
// ruleid: y2038-js-read-int32
let timestamp = view.getInt32(4);
// ruleid: y2038-js-read-int32
expires_at = buf.readInt32LE(8) * 1000;
// ruleid: y2038-js-read-int32
this.lastSeenAt = buf.readInt32BE(12);
// ruleid: y2038-js-read-int32
const header = { version: 1, sentAt: buf.readInt32BE(16) };
// ruleid: y2038-js-read-int32
const quoted = { version: 1, "createdAt": buf.readInt32BE(0) };
// ruleid: y2038-js-read-int32
const quotedMs = { 'expires_at': buf.readInt32BE(0) * 1000 };
// ruleid: y2038-js-read-int32
const publishedAt = 1000 * buf.readInt32BE(0);
// ruleid: y2038-js-read-int32
const reversed = { updatedAt: 1000 * view.getInt32(0) };
// ruleid: y2038-js-read-int32
const validUntil = buf.readInt32BE(0);
// ruleid: y2038-js-read-int32
cert.notAfter = buf.readInt32BE(4);

// ok: y2038-js-read-int32
const c = new Date(buf.readUInt32LE(off) * 1000);
// ok: y2038-js-read-int32
const updatedAt = buf.readBigInt64BE(0);
// ok: y2038-js-read-int32
const d = new Date(buf.readInt32BE(0) * 86400000);
// ok: y2038-js-read-int32
const length = buf.readInt32BE(0);
// ok: y2038-js-read-int32
const timestampOffset = view.getInt32(0);
// ok: y2038-js-read-int32
const timestampHigh = buf.readInt32BE(0);
// ok: y2038-js-read-int32
const startTimestamp = buf.readInt32BE(0) * 4294967296 + buf.readUInt32BE(4);
// ok: y2038-js-read-int32
const endTimestamp = buf.readInt32BE(0) >>> 0;
// ok: y2038-js-read-int32
timestamp.value = buf.readInt32BE(0);
