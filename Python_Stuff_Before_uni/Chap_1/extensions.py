
filetype = input("File Name: ").lower()

match filetype:
    case _ if filetype.endswith((".jpg", ".jpeg")):
        print("image/jpeg")
    case _ if filetype.endswith(".png"):
        print("image/png")
    case _ if filetype.endswith(".gif"):
        print("image/gif")
    case _ if filetype.endswith(".pdf"):
        print("application/pdf")
    case _ if filetype.endswith(".txt"):
        print("text/plain")
    case _ if filetype.endswith(".zip"):
        print("application/zip")
    case _:
        print("application/octet-stream")

#if filetype.endswith((".jpg", ".jpeg")):
#        print("image/jpeg")
#elif filetype.endswith(".png"):
#        print("image/png")
#elif filetype.endswith(".gif"):
#        print("image/gif")
#elif filetype.endswith(".pdf"):
#        print("application/pdf")
#elif filetype.endswith(".txt"):
#        print("text/plain")
#elif filetype.endswith(".zip"):
#        print("application/zip")
#else:
#        print("application/octet-stream")