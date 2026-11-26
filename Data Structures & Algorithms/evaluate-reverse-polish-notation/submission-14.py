class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []

        for t in tokens:
            if t.lstrip("-").isdigit():
                st.append(int(t))
                continue

            last = st.pop()
            first = st.pop()

            if t == "+":
                st.append(first + last)
            elif t == "-":
                st.append(first - last) 
            elif t == "*":
                st.append(first * last)      
            elif t == "/":
                st.append(int(float(first) / last)) 
        return st[-1]
                   