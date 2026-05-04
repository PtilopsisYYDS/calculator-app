import java.awt.Color;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.IOException;
import java.util.ArrayList;
import javax.imageio.ImageIO;

public class MedianPixel {

    public static void main(String[] args) {

        String path = System.getProperty("user.home") + File.separator +
                "Documents" + File.separator + "seating charts" + File.separator;

        // ----- LOOP THROUGH photo1.png → photo5.png -----
        for (int imgNum = 1; imgNum <= 5; imgNum++) {

            BufferedImage img;
            try {
                img = ImageIO.read(new File(path + "photo" + imgNum + ".png"));
            } catch (IOException e) {
                System.out.println("Problem reading photo" + imgNum + ".png");
                continue;
            }

            int width = img.getWidth();
            int height = img.getHeight();

            ArrayList<Integer> rList = new ArrayList<>();
            ArrayList<Integer> gList = new ArrayList<>();
            ArrayList<Integer> bList = new ArrayList<>();

            // ----- PIXEL LOOP -----
            for (int y = 0; y < height; y++) {
                for (int x = 0; x < width; x++) {
                    Color c = new Color(img.getRGB(x, y));
                    rList.add(c.getRed());
                    gList.add(c.getGreen());
                    bList.add(c.getBlue());
                }
            }

            int[] rBase = rList.stream().mapToInt(i -> i).toArray();
            int[] gBase = gList.stream().mapToInt(i -> i).toArray();
            int[] bBase = bList.stream().mapToInt(i -> i).toArray();

            // ----- PIGEONHOLE SORT -----
            int[] r1 = rBase.clone(), g1 = gBase.clone(), b1 = bBase.clone();
            long start = System.nanoTime();
            pigeonholeSort(r1);
            pigeonholeSort(g1);
            pigeonholeSort(b1);
            long pigeonTime = System.nanoTime() - start;

            // ----- QUICK SORT -----
            int[] r2 = rBase.clone(), g2 = gBase.clone(), b2 = bBase.clone();
            start = System.nanoTime();
            quickSort(r2, 0, r2.length - 1);
            quickSort(g2, 0, g2.length - 1);
            quickSort(b2, 0, b2.length - 1);
            long quickTime = System.nanoTime() - start;

            // ----- MERGE SORT -----
            int[] r3 = rBase.clone(), g3 = gBase.clone(), b3 = bBase.clone();
            start = System.nanoTime();
            mergeSort(r3, 0, r3.length - 1);
            mergeSort(g3, 0, g3.length - 1);
            mergeSort(b3, 0, b3.length - 1);
            long mergeTime = System.nanoTime() - start;

            // ----- MEDIAN RGB -----
            int medR = median(r1);
            int medG = median(g1);
            int medB = median(b1);

            // ----- OUTPUT -----
            System.out.println("photo" + imgNum + ".png");
            System.out.println("Median RGB: (" + medR + ", " + medG + ", " + medB + ")");
            System.out.println("Pigeonhole Sort Time: " + pigeonTime + " ns");
            System.out.println("Quick Sort Time:      " + quickTime + " ns");
            System.out.println("Merge Sort Time:      " + mergeTime + " ns");
            System.out.println("----------------------------------");
        }
    }

    // ---------- HELPERS ----------

    static int median(int[] arr) {
        int n = arr.length;
        return (n % 2 == 0)
                ? (arr[n / 2] + arr[n / 2 - 1]) / 2
                : arr[n / 2];
    }

    static void pigeonholeSort(int[] arr) {
        int[] holes = new int[256];
        for (int x : arr) holes[x]++;
        int i = 0;
        for (int v = 0; v < 256; v++)
            while (holes[v]-- > 0)
                arr[i++] = v;
    }

    static void quickSort(int[] arr, int low, int high) {
        if (low < high) {
            int p = partition(arr, low, high);
            quickSort(arr, low, p - 1);
            quickSort(arr, p + 1, high);
        }
    }

    static int partition(int[] arr, int low, int high) {
        int pivot = arr[high];
        int i = low - 1;
        for (int j = low; j < high; j++) {
            if (arr[j] <= pivot) {
                i++;
                int tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
            }
        }
        int tmp = arr[i + 1]; arr[i + 1] = arr[high]; arr[high] = tmp;
        return i + 1;
    }

    static void mergeSort(int[] arr, int l, int r) {
        if (l >= r) return;
        int m = (l + r) / 2;
        mergeSort(arr, l, m);
        mergeSort(arr, m + 1, r);
        merge(arr, l, m, r);
    }

    static void merge(int[] arr, int l, int m, int r) {
        int[] temp = new int[r - l + 1];
        int i = l, j = m + 1, k = 0;

        while (i <= m && j <= r)
            temp[k++] = (arr[i] <= arr[j]) ? arr[i++] : arr[j++];

        while (i <= m) temp[k++] = arr[i++];
        while (j <= r) temp[k++] = arr[j++];

        System.arraycopy(temp, 0, arr, l, temp.length);
    }
}