class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        n = len(rain)
        alice_count = 0
        bob_count = 0
        answer = []
        
        for i in range(n):
            bob_needs = (rain[i] == 1)
            alice_needs = (i < n - 1 and rain[i] == 1 and rain[i + 1] == 1)
            
            if not alice_needs and not bob_needs:
                answer.append("None")
            elif alice_needs and bob_needs:
                if alice_count <= bob_count:
                    answer.append("Alice")
                    alice_count += 1
                else:
                    answer.append("Bob")
                    bob_count += 1
            elif alice_needs:
                answer.append("Alice")
                alice_count += 1
            else:
                answer.append("Bob")
                bob_count += 1
                
        return answer
