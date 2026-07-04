class Solution {
    /**
     * @param {string[]} strs
     * @returns {string}
     */
    encode(strs: string[]): string {
        return strs.map(s => `${s.length}#${s}`).join('');
    }

    /**
     * @param {string} str
     * @returns {string[]}
     */
    decode(str: string): string[] {
        const result: string[] = [];
        let i = 0;

        while (i < str.length) {
        // Find the delimiter after the length digits
        const j = str.indexOf('#', i);
        const length = parseInt(str.substring(i, j), 10);
        
        // Extract the exact string based on the parsed length
        result.push(str.substring(j + 1, j + 1 + length));
        
        // Move pointer to the start of the next chunk
        i = j + 1 + length;
    }

    return result;
    }
}
