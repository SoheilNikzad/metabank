import java.lang.reflect.*;
public class EventTestRunner {
 public static void main(String[] args) throws Exception {
  int pass=0, fail=0;
  for(String name: new String[]{"ReceiptGuardTest","TransferEventGuardTest"}) {
   Class<?> cls=Class.forName("co.nilin.opex.chainscanner.ethereum.service."+name);
   for(Method m:cls.getDeclaredMethods()) {
    if(!m.isAnnotationPresent(org.junit.jupiter.api.Test.class)) continue;
    try { m.invoke(cls.getConstructor().newInstance()); System.out.println("PASS "+name+"."+m.getName()); pass++; }
    catch(InvocationTargetException e){ System.out.println("FAIL "+m.getName()+": "+e.getCause()); fail++; }
   }
  }
  System.out.println("TOTAL "+pass+" passed, "+fail+" failed");
  if(pass!=18 || fail!=0) System.exit(1);
 }
}
