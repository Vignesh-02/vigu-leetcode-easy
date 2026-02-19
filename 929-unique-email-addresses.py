# . is ignored if it is present in the local name
# everything after + is ignored if it is present in the local name

# we store simplified versions of local name and domain names
# WE use hashmap because it eliminates duplicates

# This solution is using built-in functions
class Solution:
    def unique_email_addresses(self, emails):
        unique = set()

        for e in emails:
            local, domain = e.split("@")
            local = local.split("+")[0]
            local = local.replace(".","")
            unique.add((local, domain))
        return len(unique)

# for both
# time complexity - O(n*m) - O(n)... m is the avg length of the email addresses
# space complexity - o(u) 
# both have almost the same time and memory complexity

class Solution1:
    def unique_email_addresses(self, emails):
        unique = set()

        for e in emails:
            i,local = 0, ""

            while e[i] not in ["@", "+"]:
                if e[i] != ".":
                    local += e[i]
                i += 1 

            # The loop gets stopped even when we encounter a '+ ' sign

            while e[i] != '@':
                i += 1

            domain = e[i+1:]
            unique.add((local,domain))
            return len(unique) 
               

        # for e in emails:
        #     i, local = 0, ""
        #     while e[i] not in ["@", "+"]:
        #         if e[i] != ".":
        #             local += e[i]
        #         i += 1
        #     # It could be that the string encountered a '+' sign

        #     while e[i] != "@":
        #         i += 1
        #     #We create a substring from after the "@" symbol, to the the end of the string
        #     # which is equal to the domain name 
        #     domain = e[i + 1:]
        #     unique.add((local, domain))

        return len(unique)