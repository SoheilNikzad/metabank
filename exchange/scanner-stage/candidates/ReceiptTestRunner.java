import java.lang.reflect.*;
public class ReceiptTestRunner {
 public static void main(String[] args) throws Exception {
  Class<?> cls=Class.forName("co.nilin.opex.chainscanner.ethereum.service.ReceiptGuardTest");
  Object test=cls.getConstructor().newInstance();
  int pass=0, fail=0;
  for(Method m:cls.getDeclaredMethods()) {
   if(!m.isAnnotationPresent(org.junit.jupiter.api.Test.class)) continue;
   try { m.invoke(test); System.out.println("PASS "+m.getName()); pass++; }
   catch(InvocationTargetException e){ System.out.println("FAIL "+m.getName()+": "+e.getCause()); fail++; }
  }
  System.out.println("TOTAL "+pass+" passed, "+fail+" failed");
  if(pass!=6 || fail!=0) System.exit(1);
 }
}
