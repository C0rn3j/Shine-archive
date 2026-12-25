"""   QuArK  -  Quake Army Knife

"""
#
# Copyright (C) 2000 Alexander Haarer
# THIS FILE IS PROTECTED BY THE GNU GENERAL PUBLIC LICENCE
# FOUND IN FILE "COPYING.TXT"
#

#$Header: /cvsroot/quark/runtime/plugins/maparenafilecreator.py,v 1.1 2000/07/04 17:27:26 alexander Exp $

Info = {
   "plug-in":       "Function Duplicator",
   "desc":          "Duplicate using math functions",
   "date":          "28 07 2000",
   "author":        "alexander",
   "author e-mail": "mac.@gmx.net",
   "quark":         "Version 6.0" }

from quarkpy.maputils import *
import quarkpy.mapduplicator

StandardDuplicator = quarkpy.mapduplicator.StandardDuplicator




class FunctionDuplicator(StandardDuplicator):

#    Icon = (ico_mapdups, 0)

    def readvalues(self):
        StandardDuplicator.readvalues(self)
        s = self.dup["xfunc"]
        if s != "":
            self.xfunc = s
        else:
            self.xfunc = None
            
        s = self.dup["yfunc"]
        if s != "":
            self.yfunc = s
        else:
            self.yfunc = None

        s = self.dup["zfunc"]
        if s:
            self.zfunc = s
        else:
            self.zfunc = None


    def do(self, item):

        print "self.imagenumber=",self.imagenumber
        try:
          if self.xfunc:
            print "x value=%f" % eval(self.xfunc)            
            v = quarkx.vect(item.origin.x + eval(self.xfunc) , item.origin.y ,item.origin.z)
            item.translate(v)
        except:
          print "Note: Invalid xfunc Specific/Args: %s" % self.xfunc
          return []
               
        try:
          if self.yfunc:
            print "y value=%f" % eval(self.yfunc)
        except:
          print "Note: Invalid yfunc Specific/Args: %s" % self.yfunc
          return []

        try:
          if self.zfunc:
            print "z value=%f" % eval(self.zfunc)
        except:
          print "Note: Invalid zfunc Specific/Args: %s" % self.zfunc
          return []

#        if self.offset:
#            item.translate(self.offset)
#        if self.matrix:
#            item.linear(self.origin, self.matrix)
        return [item]


#
# Register the duplicator types from this plug-in.
#

quarkpy.mapduplicator.DupCodes.update({
  "dup func":       FunctionDuplicator,
})


# ----------- REVISION HISTORY ------------
#
#
# $Log: mapdups.py,v $
# Revision 1.2  2000/06/03 10:25:30  alexander
# added cvs headers
#
#
#
#