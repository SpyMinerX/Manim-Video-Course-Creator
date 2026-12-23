// Passes raw stereo PCM to the page. Two discrete channels, so Input 1 and Input 2 of an interface stay separate.
class Capture extends AudioWorkletProcessor {
  constructor() { super(); this.n = 0; this.buf = [new Float32Array(1024), new Float32Array(1024)]; }
  process([input]) {
    const a = input[0], b = input[1] || a;
    if (!a) return true;
    this.buf[0].set(a, this.n); this.buf[1].set(b, this.n); this.n += a.length;
    if (this.n >= 1024) {
      this.port.postMessage(this.buf, this.buf.map(x => x.buffer));
      this.buf = [new Float32Array(1024), new Float32Array(1024)]; this.n = 0;
    }
    return true;
  }
}
registerProcessor('capture', Capture);
