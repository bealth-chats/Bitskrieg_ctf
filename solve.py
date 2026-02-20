import sys
import statistics

def main():
    try:
        with open('rt7-log.txt', 'r') as f:
            lines = f.readlines()
            numbers = [float(line.strip()) for line in lines]

            window_size = 20  # Window size chosen empirically
            threshold = 0.1

            message = []
            i = 0
            while i <= len(numbers) - window_size:
                window = numbers[i:i+window_size]
                variance = statistics.variance(window)

                if variance < threshold:
                    mean_val = statistics.mean(window)
                    char_code = int(round(mean_val))
                    message.append(chr(char_code))
                    i += window_size
                else:
                    i += 1

            print("".join(message))

    except FileNotFoundError:
        print("Error: rt7-log.txt not found.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
