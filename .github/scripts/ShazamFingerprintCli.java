import com.newtube.mobile.ui.search.recognition.ShazamFingerprint;
import java.nio.*;
import java.nio.file.*;
/** Live-test harness: compiles and uses the exact fingerprint implementation shipped in the APK. */
public final class ShazamFingerprintCli {
    public static void main(String[] args) throws Exception {
        byte[] bytes=Files.readAllBytes(Paths.get(args[0]));
        if(bytes.length%2!=0 || bytes.length>384000)throw new IllegalArgumentException("Invalid bounded PCM");
        short[] samples=new short[bytes.length/2];ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN).asShortBuffer().get(samples);
        ShazamFingerprint.Result result=ShazamFingerprint.fromPcm(samples);
        if(result.peakCount==0)throw new IllegalStateException("No peaks");
        System.out.println(result.uri);
    }
}
