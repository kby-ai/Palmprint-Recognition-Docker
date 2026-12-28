"""Python binding of libpalmsdk.so."""

from ctypes import CDLL, POINTER, c_char_p, c_float, c_int32, c_ubyte
import os

SDK_SUCCESS = 0
SDK_LICENSE_KEY_ERROR = -1
SDK_LICENSE_APPID_ERROR = -2
SDK_LICENSE_EXPIRED = -3
SDK_NO_ACTIVATED = -4
SDK_INIT_ERROR = -5
SDK_PALM_ERROR = -6

PALM_FEATURE_SIZE = 512
PalmFeature = c_ubyte * PALM_FEATURE_SIZE

libPath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "libpalmsdk.so")
palmsdk = CDLL(libPath)

getMachineCode = palmsdk.kbyai_getMachineCode
getMachineCode.argtypes = []
getMachineCode.restype = c_char_p

setActivation = palmsdk.kbyai_setActivation
setActivation.argtypes = [c_char_p]
setActivation.restype = c_int32

initSDK = palmsdk.kbyai_initSDK
initSDK.argtypes = [c_char_p]
initSDK.restype = c_int32

_palmFeature = palmsdk.kbyai_palmFeature
_palmFeature.argtypes = [c_char_p, c_int32, c_int32, POINTER(c_ubyte)]
_palmFeature.restype = c_int32

similarityCalculation = palmsdk.kbyai_palmSimilarity
similarityCalculation.argtypes = [POINTER(c_ubyte), POINTER(c_ubyte)]
similarityCalculation.restype = c_float


def featureExtraction(image):
    """Return (SDK code, feature) of an RGB PIL image."""
    feature = PalmFeature()
    ret = _palmFeature(image.tobytes(), image.width, image.height, feature)
    return ret, feature
