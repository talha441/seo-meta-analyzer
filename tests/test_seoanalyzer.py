import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from seoanalyzer import analyze_html
class T(unittest.TestCase):
 def test_good(self):
  html='<title>'+('A'*40)+'</title><meta name="description" content="'+('B'*100)+'"><meta property="og:title" content="x"><meta property="og:description" content="y"><meta property="og:image" content="z"><h1>Hi</h1><img alt="photo">'
  self.assertGreaterEqual(analyze_html(html)['score'],90)
if __name__=='__main__':unittest.main()
